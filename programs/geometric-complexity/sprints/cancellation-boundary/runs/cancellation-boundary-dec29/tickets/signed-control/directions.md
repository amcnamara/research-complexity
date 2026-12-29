# Which matching operation fails at three?

**A necessary condition on tied responses.** Stay on the mixed configurations of [the experiment](../../../../EXPERIMENT.md) at `f912ae246ad7765b88905ca8f86444903dc6d1a4`. Keep two products per bit and activate the third at any $r$ bits. Write $P$ for this projected hull, $Y$ for the list of $2m+r$ corresponding own-exit flags, and $R=P+Q$ for any polytope $Q$ added to it. Expose $R$ first by minus the sum of all actual row-pair indicators. In $P$ this leaves all and only the configurations with no pairs. Allow every further linear objective on that face, keeping the entire maximizing face, including ties.

Suppose there are $k$ terminal observations and a fixed real matrix $A$ with $k$ columns such that for **each** further objective the $Y$ projection of the resulting face of $R$ is a translate of

```math
A\,\mathrm{conv}\{d(M): M\text{ is an optimal matching}\}.
```

Here $d$ records the zero-one coverage of the $k$ designated vertices. Each instance can use any finite weighted multigraph with any shared auxiliaries, prescribed vertices that must be matched and arbitrary signed edge weights. Graph, translation and prices may even depend on the entire objective. Only $A$ and the observation count are shared. Then

```math
k\ \ge\ 2(m-r)+4r.
```

Thus paying one new terminal for each new flag fails by $r$, even after arbitrary simultaneous linear mixing of all terminal readings. No condition is imposed on the denominator $Q$. In particular the deficit also holds with a common cheap addition on both sides. The test measures observation dimension, with zero error and no randomness. It does not price optimizing a scalar in isolation.

## Why two works

With two ports, $k=2m$ works for $Q=0$ and for the [bit cube](control.md) at `3e493a41da93a353bd049315c7d321267a191113`. Its $Y$ projection is zero, including on every exposed face. With pairs forbidden, fix the flags of one block, maximize over the local bit and all exits compatible with them, and call the four prices $`T_{00},T_{10},T_{01},T_{11}`$. All are finite. A zero flag permits any of the other labels at that row. Repetition creates no competition across blocks. Rows outside the designated list add a constant.

Use two optional terminal vertices with edges to one common optional vertex and to each other. Give the singleton edges prices $`T_{10}-T_{00},T_{01}-T_{00}`$ and the joint edge $`T_{11}-T_{00}`$. These four matchings are exactly the four flag patterns. Add the omitted constant if values are desired. This is the local operation in the two-port construction after optimizing decorations and suppressing inactive choices. A fixed graph and $A=I$ work for all scores. The nonlinear table calculation here takes $`O(m^2)`$ gates total, with $`O(b+1)`$ bits locally on $b$-bit inputs. The argument uses this operation only on the face without pairs. It allows no inference that two covered vertices encode all choices when arbitrary actual pairs also compete.

## A family of forced edge directions

For one block of size $d$ take any nonzero $`v\in\{-1,0,1\}^d`$. Leave its bit $x$ free. For each local flag $y$ write $D=x+y-2xy$ and minimize the appropriate penalty

```math
\begin{array}{c|ccc}
v_j & 1 & -1 & 0\\[0pt]
\hline
\text{penalty} & D & 1-D & y .
\end{array}
```

Minimize all other observed flags as well. These are legal linear scores up to a constant, with coefficients of bounded magnitude and $`O(m^2)`$ bits for the complete list. For either bit the prescribed exits exist. The projection of the optimal face in $P$ is a segment whose endpoint difference is exactly $v$ on this block and zero elsewhere. For example all three flags can go together from $000$ to $111$ with no partial change optimal. A single switch in terminal coverage can change at most two coordinates. This already kills literal terminal substitution.

These directions persist with arbitrary $Q$. Faces in a common direction add, twice here because the first exposure precedes the second. Projection is linear. A sum of the segment and any polytope has an edge in the segment direction. Expose it by a functional perpendicular to the segment and generic there, avoiding ties of vertices of the other summand whose differences are not parallel to the segment. The exposed sum is a nontrivial segment. This argument requires no bound on the cost of finding that last functional.

Each such edge in a projected matching response has direction parallel to $Au$ for some

```math
u\in\{e_i,\ e_i+e_j,\ e_i-e_j:i\ne j\},
```

where all axes are included. Indeed expose the edge within the response, and take matching preimages of its endpoints. Their symmetric difference decomposes into independently reversible alternating paths and even cycles. Each switch preserves compulsory coverage. Optimality of both matchings forces every switch to preserve the primary score, and then the same argument works for the secondary score exposing the edge. Each switched point projects onto that edge. At least one component has nonzero projected difference. Only its path endpoints can change coverage. This reasoning allows signed prices, parallel choices and auxiliary vertices in common across all blocks.

## Why terminal sharing still costs dimension

There are $`(3^d-1)/2`$ forced lines per block. Choose one vector $u$ as above for each line. Process blocks in any order. Quotient the terminal vector space by the span of **the chosen vectors for earlier blocks**, and quotient the output by the earlier coordinate blocks. The linear map descends. Each new image is still nonzero and distinct as a line because its support lies entirely in the current block.

In the input quotient all remaining vectors are still axes or signed pairs up to a scalar, or zero. Each old relation either kills an axis or identifies two axes up to sign. A signed connected component is zero if killed or sign-inconsistent and otherwise contributes one independent axis. This is the signed-graph contraction rule. In this basis a subspace of dimension $s$ contains at most $`s+2\binom s2=s^2`$ such lines. Restrict to $s$ coordinates giving an injection on the subspace and count possible nonzero lines there. Consequently the new chosen vectors add at least two dimensions for four lines, and at least four for thirteen lines since $9\lt13$. Summing the dimension increments proves the bound.

The count cannot be improved by demanding just these directions. The four columns $`(1,\pm1,\pm1)`$ give all thirteen lines using axes and signed pairs in their domain. This says nothing about their ability to realize the simultaneous tied faces. General edge observations on a path can sum many internal labels. They need not have the endpoint form at all. In particular a projection of a perfect matching polytope typically uses individual edge indicators while every vertex is covered. An arbitrary lift need not supply any terminal map.

With XOR readings, $D$ is the XOR itself and $Y$ is unchanged. For a different invertible presentation apply the inverse to restore the same tested observations. The proof uses only the common map after this pullback.

## Checks and comparison

Run `python3 -B directions.py` here. [The check](directions.py) exhausts the signed masks for both arities, checks all endpoint lines from the four columns, and tests all $2{,}220$ independent triples of the rank-five configuration. The maximum in their three-dimensional spans is nine. These are finite tests. There is no Lean check of the lift or contraction argument.

The [shared-ports argument](../shared-ports/exchange.md) at `ff51d4db3c5ec6e614d63a5e68f4faf6e089889b` charges the number of alternatives with literal terminal conditions on a table. This test charges a common linear readout dimension on exposed faces, permitting arbitrary mixing but using a single optimized graph per response. It does not subsume that alternative count. For the prior exchange principle compare [Definition 9 and the following matching discussion](https://arxiv.org/pdf/2503.05548#page=8) and [Kazda, Kolmogorov and Rolínek, Lemma 59](https://arxiv.org/pdf/1602.03124v6#page=29). For contraction see [Zaslavsky, §2.3](https://arxiv.org/pdf/1303.2770#page=8). The counting combination is a deduction here, with priority open.
