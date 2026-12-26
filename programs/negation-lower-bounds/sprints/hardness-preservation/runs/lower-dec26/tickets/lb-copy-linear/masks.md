# Even favorable regional words can expose exponentially many sections

The [necessary gate count over restricted controls](sparse.md) charges distinct functions per gate. Here is why it cannot simply be read as a lower bound on ordinary gates, even with the freedom to choose the most economical realization of every path system.

**Size of the test family.** Keep $`m,D_0,J,U`$ as in (11). The union of the logical unit graphs has a matching of at least $`M/18`$ edges. Indeed every point has a neighbor by expansion. The endpoints of a maximal matching cover all vertices by their closed neighborhoods, each of size at most nine. Fix such a matching and consider every choice of $m$ of its edges as the path system. Different choices have different essential sets of site flags. They must use different controls for any realization on the entire site cube. Thus

```math
\log_2 |U| \ge \log_2\binom{\lceil M/18\rceil}{m}
\ge m\log_2(M/(18m))=\Omega_\delta(hJ^4/D_0).
\qquad (12)
```

The last equality uses $`M=\Theta_\delta(h)`$ and $`\log_2(M/m)=J-3\log_2 J+O_\delta(1)`$. This matches the order of the upper count in the sparse test.

**A linear circuit.** Cover the $`3bt-M`$ positions of $u$ by $`a=\lceil(3bt-M)/M\rceil`$ lists of $M$ distinct positions each, allowing overlap between lists to fill the last one. There are at least $M$ positions and $a$ is bounded by a constant of the designated sequence. For list $l$, with entries $`u_{l,i}`$, compute

```math
Q_l=\bigvee_{i=1}^M(u_{l,i}\land z_i).
```

Divide the site indices as equally as possible among the lists. For each index $j$ assigned to $l$ use one slot output $`Q_l\lor z_j`$. These outputs are distinct, as seen by setting every control low. Each can depend on every site. All $M$ outputs together take at most $`a(2M-1)+M`$ binary gates.

The list patterns jointly distinguish all words of $U$, so some list realizes at least $`|U|^{1/a}`$ patterns. At each output assigned to that list the section is the OR of the selected sites together with site $j$. Adding $j$ can identify at most two patterns, and different nonempty sets give distinct Boolean OR functions. Consequently on **every** admissible $U$ a linear number of distinct slot signals have at least

```math
|U|^{1/a}/2=2^{\Omega_\delta(hJ^4/D_0)}
```

nonconstant sections each. The lower bound holds even if one counts only the output gates. Just one of those outputs requires exponentially many available signals if all its sections must be present simultaneously in a circuit on $z$ alone.

**What survives.** These particular masks can be held at their high values using at most one site per list. Cutting the $a$ signals $`Q_l`$ gives only site wires and constants as sections. Thus [the cut obstruction](cuts.md#removing-shared-signals-at-the-cost-of-positive-certificates) rules out this way of attaining (2), even though this circuit easily supplies the large count (11). For this statement take all other slots constant.

One can instead use both this circuit and [the simultaneous selector array](routing.md) on separate actual slots. There is room since $`2M\le h`$ eventually by the fixed split count. The combined positive map uses $`O(h)`$ gates and simultaneously attains the lower section counts here and the lower bound on certificate cost plus alternative counts in (10) under unrestricted controls. The latter proof applies to the selector outputs in any larger implementation, since it uses only monotonicity and their specified functions. None of these examples claims the full physical matching identity. They distinguish the two resource tests from sufficiency, and they leave open an argument choosing a sparse control realization **and** a cheap cut for that same realization.
