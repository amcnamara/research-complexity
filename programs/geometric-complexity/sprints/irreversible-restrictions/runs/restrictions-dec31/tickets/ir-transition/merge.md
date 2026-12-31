# A simultaneous substitution using only the changes a row needs

This is a sufficient deletion test at a true minimum, with a missing quantitative premise. It applies to any supplied graph as well. Work in the [exact signed model](crossing.md). Choose a face $F$ of the parent exposing a full copy by $`P(x)=P_0x+b`$ onto the child with $k$ fewer labels. Take two actual adjacent cells in the relatively open normal cone and representatives $`q^0,q^1`$. Use direction $`P_0^\top u`$ at both. Let $`I_0,I_1`$ here denote the **two sides**, $`U=I_0\cup I_1`$, and $M$ the starting physical count. No independent reassignment of the signs of the comparisons is assumed.

## A signed sum for each required repair

Normalize to positive parts in topological order with linear gaps and output. Write $`y_i^s`$ for the derivative of positive part $i$ on side $`s\in\{0,1\}`$ and $`\delta_i=y_i^1-y_i^0`$. Keep all functions on the entire child price space. The gap derivative and scalar have the forms

```math
 g_i^s(u)=r_i\cdot u+\sum_{j\lt i}a_{ij}y_j^s(u),\qquad
 h_{m-k}(u)=r\cdot u+\sum_j c_j y_j^s(u).
```

The raw output includes $`b\cdot u`$. The scalar equality follows by differentiating the support over the exposed face. At each strict gap choose the winning derivative, which for a positive part is $`g_i^s`$ or zero. At ties use $`[g_i^s]_+`$. In particular $`\sum c_j\delta_j=0`$ identically, even at directional ties.

Choose a bit $`\sigma_i`$ for each gate, taking a strict side whenever possible, and target the single reading $`z_i=y_i^{\sigma_i}`$. A strict negative gap on the chosen side needs just the zero reading. For each other required row and the output use the corrections

```math
\begin{aligned}
 e_i&=\sum_{j\lt i}a_{ij}(\sigma_i-\sigma_j)\delta_j,\\[0pt]
 e_{\mathrm{out}}&=-\sum_j c_j\sigma_j\delta_j
                 =\sum_j c_j(1-\sigma_j)\delta_j.                 \qquad (28)
\end{aligned}
```

Then $`r_i\cdot u+\sum_{j\lt i}a_{ij}z_j+e_i=g_i^{\sigma_i}`$ by expansion. Use this directly at a strict positive gap, or take its positive part at a surviving tie. Add $`e_{\mathrm{out}}`$ to the output evaluated on $z$. This gives the common scalar by induction on the physical order. All consumers share the one reconstructed reading. The two output expressions in (28) permit choosing the cheaper set of ancestors. The same freedom holds for any intermediate linear sum with zero change.

Build the corrections jointly, for example by taking the union within each side of ancestors of the needed differences. Charge every physical maximum used by these repairs, allowing shared auxiliary functions and exact cancellations. One can remove raw linear terms or linear combinations of already built readings at no cost. Where repairs use mixed readings, give a single acyclic order respecting those dependencies. Repairs built from the raw child input alone automatically meet this requirement. For actual additional cost $C$, there is one graph satisfying

```math
              M'\le M-|U|+C,\qquad \Delta\ge |U|-C .                 \qquad (29)
```

In particular this removes the union for free if every required correction is linear in inputs and earlier available readings. It does not require every changed reading to be linear. For more than two successive cells on one path with the same projection, replace $`(\sigma_i-\sigma_j)\delta_j`$ by the signed telescope from cell $`\sigma_j`$ to cell $`\sigma_i`$ of gate $j$'s successive changes. For the output use any one common reference cell in place of $`\sigma_i`$. The proof is identical by summing the differences first. Pay for one joint auxiliary graph across the whole path. This extends the test without adding separate savings.

## Exact price for a fixed list of alternatives

The following finite test can price $C$ or be applied directly to common intermediate readings of the two derivatives, ending with the scalar. It allows different parts of the output to use different sides. For example, decompose a linear combination of changes that vanishes modulo raw forms into relations, and request the corresponding common sums, adjusting the raw parts. Such relations always include the output identity. More explicitly, choose a basis from the $`\delta_j`$ modulo raw forms, with indices $Z$. Write $`\delta_i=\sum_{j\in Z}t_{ij}\delta_j`$ modulo raw for $`i\notin Z`$. Then

```math
          y_i^0-\sum_{j\in Z}t_{ij}y_j^0
             =y_i^1-\sum_{j\in Z}t_{ij}y_j^1
             \quad\text{modulo raw}.
```

Weighting the left expressions by $`c_i`$ for $`i\notin Z`$ gives the entire nonlinear output since $`c_j+\sum_{i\notin Z}c_i t_{ij}=0`$ for each basis index. Either expression for each request is legal after its raw correction. Even high rank alone need not force expensive repairs if the requests share ancestors.

Fix the following data.

1. Give an ordered list of exact requested functions. The required output or corrections must be linear in them and the available inputs. Give two computations of each request, allowed to read earlier requests. All identities are global in $u$. For finite piecewise linear candidates they can be checked on the full-dimensional pieces of a common refinement and extended by continuity.
2. Pay a common base of $`c_*`$ maxima once. For request $i$ record the full sets $`L_i\subseteq L_*`$ and $`R_i\subseteq R_*`$ of remaining physical maxima needed on its two alternatives. Treat the two inventories as disjoint. Include all ancestors back to the raw inputs, common base or explicitly available earlier requests. Each label has one fixed computation whenever used. Require a common acyclic order for the recipes with earlier requests substituted. One safe implementation uses two fixed side graphs and raw-input ancestors only, pooling labels within each side. Identical shared work may be transferred to the common base and paid there. No assumed sharing between incompatible realizations is allowed.

Form a bipartite graph on the inventories, putting in all pairs of $`L_i\times R_i`$ for every request. For $`D\subseteq L_*`$ write $`\Gamma(D)`$ for its right neighbors. The exact minimum price for these fixed alternatives and their prescribed ancestor sets is

```math
 c_*+|L_*|-\max_{D\subseteq L_*}\big(|D|-|\Gamma(D)|\big).           \qquad (30)
```

Indeed, omit $D$ on the left. For each request meeting it use the right computation. All other requests can use the left. The union of right labels used is precisely $`\Gamma(D)`$, with repetitions counted once. Unused retained left gates can be discarded. Conversely any choice omitting exactly $D$ on the left must include every one of those neighbors. These two bounds give equality. Equivalently each complete bipartite piece needs one of its shores in a vertex cover. The optimization is the classical Hall deficiency calculation. [Goemans, Lecture notes on bipartite matching, Theorem 1.5 and exercise, p. 6](https://math.mit.edu/~goemans/18433S15/matching-notes.pdf#page=6) gives the matching interpretation. The direct argument here suffices.

[Requests.lean](Requests.lean) verifies the two row identities pointwise, coverage of the requests by the construction, necessity of the neighbor set, and the finite cardinality identity. The existence of legal recipes, the DAG argument and the rate implications remain hand arguments.

## Record inequality and adverse test

Let $`\tau=1-f(m-k)/f(m)`$ from [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length). At a strict low record for the minimum, **every** direct realization of the requests for the whole child satisfies

```math
 M-c_*-|L_*|+|D|-|\Gamma(D)|\lt M\tau
             \qquad\text{for all }D\subseteq L_* .                   \qquad (31)
```

For the correction version replace $M$ on the left by $`|U|`$ by (29), keeping $`M\tau`$ on the right. Thus sparse strict sets lead to a concrete alternative test. If a group of left computations is large but every request it touches can be met by a much smaller union of right computations, one gets a paid net deletion. For example if $`c_*+|L_*|=M-s`$ for a direct construction, $`|D|\ge\gamma M`$ and $`|\Gamma(D)|\le(1-\eta)|D|`$, the saving fraction is at least $`s/M+\eta\gamma`$. The overlap of the **opposite ancestors** is what can make this grow. The left gates need not be strict.

For the [supplied example](crossing.md), use one pruned tree per side, each of size $N-1$, and consider any direct lists with $`c_*+|L_*|=c_*+|R_*|=N-1`$ whose selected computations stay in $S$. By [(25)](span.md), every $D$ has $`|\Gamma(D)|\ge |D|`$. Even though there are $B$ exclusive strict choices per retained side, the largest extra saving in (30) is zero.

For (28) applied to the retained tree with one common $T$ control, both sets of closers can be strict-substituted, leaving only $Bd+B-1=N-B-1$ maxima. Thus any correction graph keeping the resulting readings in $S$ must spend at least $B$ more, even for the scalar alone. **Exactly $B$ suffice.** Choose the negative side everywhere except at $U$ in (20), where the positive side makes the reading zero. Both closers now give zero. Compute $`[b-A_d]_+=C_d-A_d`$ once per block from its already available prefix. Use it at every subsequent occurrence of the missing negative-side closer, including linear paths to the output. This realizes all required corrections with one extra hinge per block. The complete vector update costs $`Bd`$ extra over one derivative by (24). These are different tasks. None of the examples proves the expansion inequality for arbitrary minima.
