# Initial nullity intervals for matching and even components

**Confirmed for both predicates.** The [construction](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) and [size comparison](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/result.md) at `a9042377fa3345a31092e041a0a60c1460a49680` meet the assigned claims. The upper bound is unconditional. The lower bound exponential in the smaller of the cap and the side uses the stated subcubic separation assumption. The freeze records exposure to earlier interval, parity and host work. Before inspecting this pin I derived the alternative below, which chooses masks using only the graph in the covering argument.

Put $`N=n^2`$ for $`n\ge1`$. Each of the $N$ bipartite edges has an independent input $`x_e`$. Count $`d=|E|-2n+c`$ with isolates in $c$. For either perfect matching (PM) or all components of even order (EVEN), a deterministic nonuniform one-output DAG can accept **all** yes graphs and reject all no graphs of nullity at most $`D\ge0`$ using

```math
O\bigl((h+1)n^8\,16^h\bigr),\qquad h=\max(0,2D-1).
```

This suffices for the requested $`3D`$ in place of $h$. All gates are binary AND and OR. Constants, wires and fan-out are free. No depth bound, negations, input advice or runtime randomness are needed. The masks are fixed nonuniformly for the side and cap.

## Why local checks suffice with the right masks

Use a Boolean variable per edge with permission bits $`(1,x_e)`$ for zero and one. At every vertex require exactly one incident one for PM, or an odd sum for EVEN. The latter witnesses EVEN because incidence sums over a component are even. Conversely, if every component is even, pair its vertices and take the symmetric difference of paths joining the pairs. An isolated vertex fails both checks.

A mask is a fixed subset of the $N$ positions. A list of $h$ masks supplies $h$ additional parity checks on the **witness**. For each of the $`2^h`$ choices of their right hand sides, filter the domains using every vertex and mask check.

* In parallel, retain a value only if it was permitted and each incident check has some supporting tuple using current permissions. A true common witness survives by supplying its own tuples. Each strict round removes a bit, so $`2N`$ rounds suffice for a fixed point. Require nonempty domains and a permitted tuple for every check, including empty masks.
* For each check, combine segment summaries for attainable counts zero and one (exactly-one) or attainable even and odd sums (parity). For each output state OR the ANDs of the pairs giving that state. Counts above one cannot return to one. Prefix and suffix summaries share work across all omitted positions. This costs linear size in the arity plus one. The Boolean operations act on possible values, so testing parity this way uses only positive gates. There are $`2N`$ vertex incidences and at most $`hN`$ mask incidences. A branch costs $`O((h+1)N^2)`$ gates with the guards.
* OR the branches for one list, then AND across lists. A yes graph passes every list by taking the word of its witness. This proves completeness regardless of nullity.

For soundness, call an edge free in one passing branch when both values survive. No check can have exactly one free edge. With all other values fixed, its equation allows at most one value there. Thus the final free edges form a *stopping set*, meaning every check meets them zero times or at least twice.

Start a paper calculation with all **present** edges. A row is a vertex scope or a mask. If a row meets the remaining edges at exactly one position, remove that edge. No removed edge can belong to the final stopping set, inductively, since absent edges were fixed from the start. If this clears the graph, every passing branch has only singletons. The guard tuples now agree everywhere and give a witness in the input graph. [Cover.lean](Cover.lean) proves this implication using the pinned [local support lemma](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/Isolation.lean). The clearing order uses only the graph and row scopes. It works simultaneously for **every** word, even though different passing branches can fix different values.

## Independent count of the required steps

Repeatedly remove edges at leaves until every nonisolated vertex has degree at least two. This is free in the calculation because vertex scopes are already present. Leaf deletion preserves nullity. Ignore isolates. For each remaining component of nullity $r$ charge $`2r-1`$. Each such component has $`r\ge1`$ by the degree sum. The total charge is at most $h$ under the cap.

A mask hitting exactly one remaining edge allows its deletion. Strip leaves again. There are three possibilities.

1. A nonbridge on the last cycle leaves a tree, removing one unit.
2. A nonbridge in a component of nullity at least two preserves connectivity and lowers nullity by one, removing two units.
3. A bridge splits a component into two parts each containing a cycle. Only the endpoint of the deleted edge on each side can have degree below two. A singleton side would originally have had degree one, and a larger tree would have at least two leaves. The two positive nullities sum to the old one, so total charge drops by one.

Deleting leaves leaves all cycles intact and cannot separate two surviving vertices of the same component. Hence at most $h$ mask hits suffice, **for any choices of the hits**. Joining $D$ disjoint even cycles in a chain with bridges shows that this worst-order count is attained for $`D\ge1`$ on sufficiently large graphs. Remove the bridges first, then one edge per cycle. This example concerns the deletion order only.

### Audit of the pin's count

The pin instead first filters by vertex checks and uses the graph of free edges at that fixed point. A failed guard already rules out a witness. This subgraph has no vertex of degree one and its nullity cannot increase. In a component of nullity $r$ that is not a cycle, contract the degree-two chains for counting purposes. Each uses two branching incidences, including when both ends are at the same vertex. The number of such incidences is at most $`3\sum_v(\deg v-2)=6(r-1)`$ over nonisolated vertices of this component. A pure cycle contributes one class. This proves the pinned $`3D`$ bound. In supported subdomains a degree-two meeting propagates fixedness in either direction, by the same no-single-free-edge observation. A mask hitting one edge of the remaining classes therefore settles its entire class. This verifies the original counting and quantifier order independently of the sharper count.

## Paying for all schedules

Let $`L=\lceil\log_2 N\rceil`$. In each of $h$ fresh rows, give each position an independent uniform $L$-bit label. For scale $`j\in\{0,\ldots,L\}`$ use the positions with the first $j$ label bits zero. Thus scales within a row can share labels. For a fixed graph, when $m$ positions remain after leaf removal, inspect scale $`j=\lceil\log_2 m\rceil`$ in the next row. With $`q=2^j`$ the conditional probability of one hit is

```math
\frac{m(q-1)^{m-1}}{q^m}\ge\frac14.
```

For $`m=1`$ the hit is certain. Otherwise, at fixed $q$ the probability is nondecreasing from $`m=q/2`$ to $`m=q`$, since the successive ratio is $`(m+1)(q-1)/(mq)`$. At the left endpoint Bernoulli's inequality gives at least $`\tfrac12(1-(q/2-1)/q)`$. [Peeling.lean](Peeling.lean) checks the integer inequality as well as the charge calculation under the three component transitions.

The inspected indices never increase. Once finished, pad with zeros. The probability of a clearing schedule in one table is at least $`4^{-h}`$ by conditioning on earlier rows. No column choice depends on the new row. For $`T=(N+1)4^h`$ independent tables, a union bound over graphs gives failure probability at most $`2^N\exp(-T4^{-h})\lt1`$. Fix a successful collection. This graph-only argument even permits the same masks for both predicates. The pinned variant works separately with its deterministic base partition for each graph and predicate.

Every table uses all $`\binom{L+h}{h}\le2^{L+h}\le2N\,2^h`$ nonincreasing schedules. The derived gates do no leaf detection or adaptive column selection. Including all outcomes, reductions and branches costs

```math
O\!\left((h+1)N^2\,(N+1)4^h\,2N\,2^h\,2^h\right)
=O\!\left((h+1)N^4\,16^h\right).
```

At $`D=0`$ the empty list suffices. The construction makes no claim of an efficient uniform procedure to find covering tables.

## The weak promise and the lower bound

If a monotone circuit is correct only at $`d\le D`$, it already accepts every yes graph. A perfect matching is itself a forest. For EVEN, a spanning forest retains each component's vertices. Each gives a yes subgraph of nullity zero. Thus the two versions have identical minimum size $`s(n,D)`$ for each predicate.

All $N$ inputs matter by comparing a matching containing the chosen edge with that matching minus the edge. These two forests disagree for both predicates. In the output cone with $s$ binary gates and $u$ source vertices, connectedness gives $`s+u-1\le2s`$. Consequently $`N\le s+1`$, including a direct output. At side one both predicates are the lone wire and $`s=0`$.

**External premise only for the exponential lower bound.** I used the assigned separation hypothesis in the form of [Cslib Frontier, `exists_hard_graph`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L76-L91) and its [node and surplus definitions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L57-L126). For fixed $`c_0\gt0`$ and all sufficiently large sides $r$, some subcubic bipartite host requires at least $`2^{c_0 r}`$ monotone nodes to accept its perfect matchings and reject every subgraph having a union of components with one more right than left vertex. That union has odd order, precluding both predicates. Hardness for deciding PM by itself would leave the EVEN inference unsupported.

The pin takes $`r=\min(n,\lfloor D/3\rfloor)`$ using just the number of edges. One can take $`r=\min(n,\lfloor3D/4\rfloor)`$. In a connected simple subcubic bipartite graph on $v$ vertices with $b$ edges, $`3(b-v+1)\le2v`$. For $`v\ge6`$ use $`2b\le3v`$. For smaller components use $`b\le\lfloor v^2/4\rfloor`$. This gives nullity at most $`4r/3`$ in every subgraph on the fixed shores, with equality on disjoint copies of the complete three-by-three graph.

Pad the chosen host with $`n-r`$ isolated matched pairs, set all other positions to zero, and use the host edges as variables. The padding preserves nullity and both answers. In the external gate graph one may use empty conjunctions and disjunctions for constants. Even charging all input nodes gives

```math
2^{c_0r}\le s+N+2\le 2(s+2).
```

[Cost.lean](Cost.lean) checks the component arithmetic, summation, side choice, padding, node inequality and the abstract weak-promise implication. Since $`4r+3\ge3\min(n,D)`$, the input bound absorbs bounded sides and additive constants. Combining the two lower estimates gives the lower half of

```math
\log_2(s(n,D)+2)=\Theta\!\left(\log_2(n+1)+\min(D,n)\right)
```

with constants independent of $n,D$. For the upper half use the mask construction through $`D\le n`$. For larger $D$, match the first $i$ rows to each $i$-element column subset by OR over the last chosen column and AND with its edge and the preceding subset entry. The empty entry is true. This uses $`O(n2^n)`$ gates. For EVEN require a crossing edge for every odd vertex subset, at cost $`O(N4^n)`$. An odd noncrossed set exists exactly when there is an odd component.

## Verification and source comparison

* I verified all five pinned digests and replayed [Isolation.lean](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/Isolation.lean) and [controls.py](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/controls.py). The pinned Lean proof obtains a single witness under support and class isolation. My `BottomCover.all_words` uses its `Isolation.second` lemma with a different clearing certificate. On Lean 4.19.0 the printed axioms across the replay and new files were subsets of `propext`, `Classical.choice` and `Quot.sound`. Translating graph operations into the component transitions, realizing the support updates by gates, the probabilistic existence argument, and the asymptotic comparison are hand deductions. I checked the two Frontier source files at `377e003c2f0a2316cacab66131eab604dc40ad76` against the public bytes without rebuilding the library.
* The original stretched side-16 example reproduced one PM and 49 EVEN false positives with vertex checks alone. The final masks eliminated them. The pinned probability check passed on 2,716 class profiles.
* [circuits.py](circuits.py) tests the alternative directly from the raw graph domains. It compares packed positive gates against permutation enumeration and component merging on all 66,066 graphs through side four, including high-nullity yes instances. The caps ran from zero through 1, 2, 4 and 2 respectively. At side four and cap two the finite sample retained 73 schedules of eight words each. The structural check tested 100,319 pivot choices on distinct leaf-stripped graphs, including 144 bridges. Twenty chains of cycles of varying lengths attained the worst-order bound. These finite tests establish neither the table count for all lengths nor any gate lower bound.
* [Clementi, Monti and Silvestri, proof of Theorem 3.1](https://arxiv.org/pdf/cs/0107011#page=8) use dyadic isolation for a single set. [Bessière et al., Theorem 2](https://arxiv.org/pdf/0905.3757#page=4) relate consistency checking to monotone circuits. The no-single-hit condition also appears in [Schwartz and Vardy, §II](https://arxiv.org/pdf/cs/0503058#page=2) for erasure decoding. Here the extra checks have freely enumerated right hand sides. The issue is one economical family of ordered checks covering all low-nullity inputs. The [earlier interval proof](https://github.com/amcnamara/research-complexity/blob/380d9dd23831da0885f05810c0ef2e15ead7b0f2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md) paid separately for every deletion position at every additional level. I sampled references and citations for the isolation preprint, its [journal record](https://doi.org/10.1016/S0304-3975(02)00851-4) and the consistency preprint. The local index had stale semantic vectors, S2AG CS through 10 November 2026, missing outgoing references for these preprints and arXiv metadata through 25 December 2026. Priority remains open.

Replay from the repository root with project Lean on the path. `Cover.lean` imports the pinned parent module, compiled temporarily here.

```sh
d="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom"
python3 -B "$d/circuits.py"
(cd lean && lean "$d/Cost.lean" && lean "$d/Peeling.lean")
python3 -B - <<'PY'
import os, pathlib, subprocess, tempfile
with tempfile.TemporaryDirectory() as tmp:
    src = pathlib.Path(tmp) / "Isolation.lean"
    rev = "a9042377fa3345a31092e041a0a60c1460a49680"
    parent = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/Isolation.lean"
    src.write_bytes(subprocess.check_output(["git", "show", rev + ":" + parent]))
    subprocess.run(["lean", "--root=" + tmp, "-o", str(src.with_suffix(".olean")),
                    str(src)], cwd="lean", check=True)
    subprocess.run(["lean", "../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/Cover.lean"],
                   cwd="lean", env=dict(os.environ, LEAN_PATH=tmp), check=True)
PY
```

The verdict for `middle` covers the two assigned predicates on **initial** nullity intervals. At a high starting nullity the number of required pivots in this argument can grow with the starting value even when the interval is short. No shifted or central interval conclusion is part of this check.
