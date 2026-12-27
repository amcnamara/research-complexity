# Independent cut count and adverse circuit tests

The first test for `l2-check-cap` asked whether arbitrarily interleaved requests or a jump in rank could use up a claimed saving. This is an alternate count for [the assigned graph and budget](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md). I obtained the cut estimates before opening that proof, after reading [the earlier supervisor construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#contract-connected-groups). I then formalized the interval implication and tested the circuit with adverse answers on inconsistent signs.

## Count the low-degree vertices

Keep the prescribed $`\Delta,q,L,A,J,n`$ and let $m$ count links in the original skeleton. Use $N$ and $R$ for order and total deficit **before** fillers. Let $T$ count all tuple vertices and $Z$ count degree-two tuple vertices. Every other tuple and every tree interior has degree three. Each of the $n$ anchors has degree one. Put $`b=q(Ln+m)`$, the number of ordinary trees, excluding the anchor trees.

The leaves counted with multiplicity total $`3T-Z+n`$. Each trivalent tree adds two fewer interiors than leaves. Thus

```math
N=4T-Z-2b,\qquad R=N+Z+2n,\qquad 3N-2R=4T-3Z-2b-4n\ge0 .
```

Indeed $`T\ge Lnq^2`$, $`2b\le 3Lnq`$, $`Z\le T`$ and $`L,q\ge4`$. This coarse bound allows us to pay for all skeleton crossings separately.

Let $z$ count filler isolates, $`t\le4`$ count filler edges, $r$ count core vertices and $k$ count core cycles. We have $`r=R+4z+6t`$ and $`v=N+2t+z+r`$. Keep the original skeleton blocks, with link tree interiors at the earlier endpoint. Keep core cycles intact. Put **each** filler vertex with the cycle of its first matched request. Its other requests might all leave. A cycle absorbs at most $`J+3`$ such vertices since its positions each serve one unit.

Write $C$ for the number of crossing edges. Only $`a=mq^3\le v/80`$ edges leave through the original links, since each opposite socket has exactly $`q^3`$ tuples and one leaf edge per tuple for its link. Core links contribute at most $`c=\lfloor\Delta k/2\rfloor\le v/2000`$ since $`k=\lfloor r/(J+1)\rfloor`$. Chords stay internal.

**Every matching.** Even ignoring the savings at endpoints of filler edges,

```math
C\le a+c+t+r-z\le v/80+v/2000+3v/5+11t/5 .
```

The last bound uses $`5(r-z)-3v=2R-3N+6t`$. For $`v\ge10000`$ this gives $`C\le0.62v`$.

**Ordered matching.** Merge cycles wholly matched to one original block into it. Each such block has bounded size, hence bounded total requests, even allowing the whole trivalent interiors at each incident link. Each original request interval meets at most two partially covered cycles. This costs at most $`p=2n(J+3)`$ crossings in all. The given constants yield $`10000p\le v`$, since $`v\ge10(4L+2)q^3 n`$ and $`2000(J+3)\le(4L+2)q^3`$ for $`q\ge64`$. Each filler vertex has three or four consecutive requests, so only a split at a boundary costs any request crossings. There are at most $k$ split filler vertices and at most three losses each. Consequently

```math
C\le a+c+t+p+3k,\qquad 3000k\le v .
```

In particular $`C\le0.015v`$ for $`v\ge10000`$. These are estimates for **all** allowed placements within cycles. They require no expansion.

## Charge the last rank and all intervals

A list's affine dimension is at most its boundary length. The sum therefore has at most $`D+1=2C+1`$ levels, counting zero. This extra one matters. Starting from the coherent all-zero assignment, allow the two addresses independently at one more boundary incidence at a time, keeping all corresponding product tuples and internal addresses zero. The projected lists are cubes. Each step raises the score by exactly one and the input remains positive. A rank selector must allow all these levels.

Use $`B=\lceil(D+1)/w\rceil`$ leaves before padding. In the arbitrary case take $`w=5`$, in the ordered case even $`w=4`$ suffices. The coarse cut bounds give respectively

```math
64 B\le16v,\qquad 2048 B\le16v
```

for $`v\ge10000`$. These slightly stronger integer estimates directly imply the two savings by taking ceiling logarithms. Padded nodes need only constant-false split tests beyond the score range. This threshold on $v$ certifies the rounding given a graph. The cap additionally needs $v$ large enough for the fixed circuit constants.

## Machine checks and what they assume

Run from the checkout root with Python 3.10 or later, Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap
python3 -B "$d/checks.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cap.lean")
```

[Cap.lean](Cap.lean) checks the deficit implication, first lexicographic difference, the ceiling-log lemma and its two applications under the displayed counting hypotheses. `Tests.window` proves the recursive answer at any common start $u$ and remaining width $w$ is precisely

```math
\mathrm{live}\ \land\ [R_0\ge u]\ \land\ \big([R_0\ge u+w]\lor F\big).
```

Here $`R_0`$ is the current score and $F$ the decision on live lists. The hypotheses give the effect of each restriction, downward preservation of falsity, correct evaluation with both signs and monotonicity in the slots for negative literals. The proof handles any rank loss. The lex lemma uses no axioms. The deficit lemma reports `propext` and `Quot.sound`. The other four also report `Classical.choice`. Graph construction, the sign hypotheses, gate implementation and the eventual absorption of constants remain hand arguments.

[checks.py](checks.py) uses no parent code. Its finite tests passed.

* 222 integer checks use the actual $`q=2^{32784}`$ near powers of two, including all five adjustment residues. For 106 four-row request vectors the test enumerates 216,024 matchings modulo permutations within a vertex. In each case the lexicographically least sorted rows allocate successive core labels in order. Interleaving the original block labels breaks the block ordering implication.
* Of 3,436 strict hyperplane restrictions in dimensions one to three, 230 empty the list and 1,384 drop more than one rank while staying nonempty. The reference affine hull uses closure under ternary sums.
* A four-vertex multigraph control has two groups, each with three internal parallel edges, and two crossing edges. The test enumerates all 256 Alice assignments, all 65,536 Bob tables and each possible charge location. Closing the projected pairs of lists gives 175 upward and 73 downward pairs. All obey the claimed decision. The control stresses repeated edges and cancellation. It is a small test of the group operation.
* The binary circuit test evaluates 24,340 list inputs counting widths one through five on four configurations, including a triangle, parallel edges, a path with an idle group and no crossings. Truth tables pack one bit per word. Only one aggregate comparison per depth is inverted. To stress the sign substitutions, the test ANDs the ordinary answer with all pairwise ORs. A pair of low signs kills that term. Separately it accepts if any pair has two high signs. These are the adverse directions on true and false inputs respectively. Consistent signs use exhaustive boundary assignments for this small test. The general gate bound uses elimination. Every final output and live selector agrees with direct evaluation, including the complete rising chains.
