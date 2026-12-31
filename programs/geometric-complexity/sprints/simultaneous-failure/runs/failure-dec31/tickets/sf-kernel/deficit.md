# A large shared deficit after every change of representatives

**KERNEL · Structural obstruction for [slack](../../../../../../OBLIGATIONS.md).** The [sprint](../../../../SPRINT.md) asks for a common correction on one panel or a cubic price for simultaneous failure. The failure can occur for an independent addition costing only $4n$ extra inequalities across the two bodies. Even the supports after reoptimization can be made arbitrarily bad on **all but one row of every panel**. Only $n$ fixed sums of mandatory facet rows are needed to witness the failures.

This rules out extracting the witness from an arbitrary supplied cone by changing representatives alone without exploiting the initial size bound. **The cubic decision stays open.** The starting cost is carried in full. In particular a proof by contradiction using the subcubic hypothesis still has to exclude the starting pair.

## Statement

Let $`C_n`$ be the binary correlation polytope in the $`D=n(n+1)/2`$ singles and unordered products. Start with **any** nonempty real polytope $`Q_0`$ and $`R_0=C_n+Q_0`$ with real lifts of costs $`a_0,b_0`$. The usual free equations, affine outputs and unbounded fibers are allowed. Use the [moving cube](https://github.com/amcnamara/research-complexity/blob/992bb80a75c7a56a9dd0028b4c80212d6e4aaed1/programs/geometric-complexity/CONTROL.md#why-this-cannot-settle-the-problem) on singles as common padding. For $`n\ge3`$, with $`e_i`$ the single axes, write

```math
g_i=(n+1)e_i-\sum_j e_j,\qquad Z=\sum_i[0,Mg_i],\qquad Q=Q_0+Z,\qquad R=R_0+Z.
```

Here $`R=C_n+Q`$ identically and we count the $2n$ interval bounds separately on each side. Fix $`L\gt1`$. We specify the scale $M$ below, independent of any later prices. For **every** finite price set $W$ containing the required facet normals, and any finite generating list of $Q$, there is a supplied nonnegative factorization of the full translated slack matrix with

```math
 r\le a_0+b_0+4n+8\binom n2=a_0+b_0+4n^2.                    \qquad (1)
```

The two blocks can have disjoint generators. The refinement of the existing slack terms that gives the obstruction uses the same rule at all real prices, including ties.

Use **any** panel in $W$ with selector $z$, data labels disjoint from $z$, and prices $`w_A`$ of score $`-(z-\sum_{i\in A}x_i)^2`$ for nonempty data subsets $A$. Use the origin and all singleton columns $`c_i=p(1_{\{i,z\}})`$. All the other sprint columns can be retained. Write $`H(y)(w)=h_{C_n}(w)-w\cdot y`$, $`K=U\mathbb R_+^r`$ for the column cone of the left factor, and consider **every** signed shift $q$ with

```math
 X_q=\{y:H(y)+q\in K\}\ \supseteq\ \{0\}\cup\{c_i:i\text{ in the panel}\}.
```

This includes every $`q=Ud`$ feasible in (2) of the sprint, with unrestricted changes of all the representatives modulo $`\ker U`$. The required facet rows bound $`X_q`$, and it is a polytope by projection. Feasibility for the full list follows by using the slack column of any one translation in the negative block as $q$. For **every two distinct rows of the panel**,

```math
q(w_A)+q(w_{A'})\ \ge\ h_{X_q}(w_A)+h_{X_q}(w_{A'})\ \ge\ L-1.                       \qquad (2)
```

Each separate support is nonnegative. Consequently the mean on every subfamily of at least two rows is at least $`(L-1)/2`$ by summation, in particular $`E\ge(L-1)/2`$ in the sprint. At most one row can have support below this bound. For any row law $`\pi`$ the mean is at least $`(L-1)\min(1/2,1-\max_A\pi_A)`$. Indeed if the minimum is $`s\lt(L-1)/2`$ then all other values are at least $`L-1-s`$. A row alone always allows zero offset there by choosing its own maximizing translation.

Thus at $`L\gt3`$ even a menu of shifts needs one choice per successful row at unit loss. With $`N=2^{4k}-1`$ and $`k=\lceil24\log_2 D\rceil`$, a menu of fewer than $`N/D`$ shifts cannot reach the proposed fraction on this cone.

## A certificate visible in the cone

For each unordered pair $`e=\{i,j\}`$ let $`v_e`$ be the negative pair axis. This is a mandatory facet direction of $`C_n`$. The origin, singleton words and all two-element words except $e$ give $D$ affinely independent points on that face, by reading pair entries first. Normalize its row to $`v_e`$ by positive scaling. If several positive multiples occur, use the same scaling rule on them all.

Let $`u_w`$ be row $w$ of $U$. The only inequalities on the cone needed for the lower bound on the offsets are

```math
u_{w_A}+u_{w_{A'}}\ \ge\ L\sum_{e\ni i}u_{v_e} \quad\text{componentwise whenever }i\in A\mathbin{\triangle}A'.    \qquad (3)
```

Indeed the origin gives $`q(v_e)\ge0`$ for all $e$. On $`c_i`$ the sum of the incident measured slacks is one, and the two panel slacks sum to one. Apply (3) to **any** nonnegative preimage of $`H(c_i)+q`$. This proves the bound on the offsets in (2) even if the cone is replaced by any subcone retaining feasibility.

Equivalently, for unit mass at each of these two rows, transfer $`L\sum_{e\ni i}\delta_{v_e}`$ to the origin and put the signed remainder on $`c_i`$, where $`\delta_w`$ denotes a unit row mass. Inequality (3) gives dual feasibility in the sprint's (3) after normalization. Only the index $i$ chooses the transfer. Averaging over distinct pairs gives the uniform certificate. Counting these pairwise violations as independent kernel requirements would overcount.

## Why the full slack cone can satisfy (3)

Use the standard support slacks $`S_j=h_Q-w\cdot q_j`$ and $`T_{xj}=h_R-w\cdot(q_j+p(x))`$ at every row. In either block a column $c$ comes from a fixed base point $y$ in $`Q_0`$ or $`R_0`$ and fixed cube parameters $`t_i\in[0,1]`$. Pick one decomposition per point before evaluating any rows. For the translated columns one may use the decomposition of $`q_j`$ with $`p(x)`$ added to the base. Equal points can also use the same decomposition. Put $`F_c(w)`$ for the column value. Its base part is the support slack of $y$ in the appropriate base body. The rest consists of the ordinary interval terms

```math
\sum_i\sum_{a=0}^1 P_i^a(w)\lambda_i^a,\qquad (P_i^0,P_i^1)=M\big([w\cdot g_i]_+,[-w\cdot g_i]_+\big),\qquad (\lambda_i^0,\lambda_i^1)=(1-t_i,t_i).
```

The pair measurements $`F_c(v_e)`$ depend only on the base. Let $B$ exceed the sum over all pairs of their coordinate widths in $`R_0`$. This also bounds the corresponding sum in $`Q_0`$ since $`0\in C_n`$. Take $`M=LB`$. Thus the following column fractions are nonnegative and each incident sum is at most one in the formulas below.

```math
 \theta_e=F_c(v_e)/B,\qquad \eta_i=1-\sum_{e\ni i}\theta_e.
```

Refine the supplied terms separately in each block. The table gives left coefficients away from the measured rays, at a normalized measured ray $`v_f`$, and the corresponding right entry at $c$.

| Terms | Other prices $w$ | At $`v_f`$ | Column entry |
|---|---|---|---|
| Base terms | Original base coefficients | $0$ | Original base entries |
| Label $i$, orientation $a$ | $`P_i^a(w)`$ | $0$ | $`\eta_i\lambda_i^a`$ |
| Pair $`e=\{i,j\}`$, orientations $a,b$ | $`P_i^a(w)+P_j^b(w)`$ | $`B\,{\bf1}_{e=f}`$ | $`\theta_e\lambda_i^a\lambda_j^b`$ |

At each measured ray summing the four orientations returns exactly $`F_c(v_f)`$. At every other price sum out the other endpoint in each pair term. The coefficient on each original interval contribution is $`\eta_i+\sum_{e\ni i}\theta_e=1`$. This checks every cross term, independently of the base support or the maximizing vertices. The base terms come from the supplied lifts by support duality with one preimage per point. Each block uses its own base count plus $`2n+4\binom n2`$ terms, giving (1). This is deliberate redundancy in a lower-bound test. No cost of the original pair has been saved.

For $`i\in A\setminus A'`$ one has

```math
w_A\cdot g_i=1+|A|-(n+1)\le-1,\qquad w_{A'}\cdot g_i=1+|A'|\ge1 .
```

Thus each orientation at $i$ contributes at least $M$ on the sum of these two rows. Each generator that is nonzero on the right of (3) is an incident pair term with measured coefficient $B$. This proves (3), including the reversed order by interchanging the rows. The proof uses no link between the supports of the factors of the two blocks.

## Why changing the support multipliers cannot help

Fix $`i\in A\setminus A'`$ and take any representation of $`H(c_i)+q`$ in the cone. For $`e=\{i,z\}`$, let $`m_0,m_1`$ be the total coefficients of its generators with the indicated orientation at $i$, summed over both blocks and the two orientations at $z$. No product assumption on these coefficients is available or needed. The single measured row gives

```math
 B(m_0+m_1)=1+q(v_e)\ge1 .
```

Transfer all these coefficients to orientation zero at $i$, keeping each block and the other orientation fixed. No measured entry changes. The change at every other price $w$ is

```math
 m_1(P_i^0(w)-P_i^1(w))=M m_1\,w\cdot g_i .
```

This identity holds at measured prices too since they vanish on singles. Hence $`c_i-Mm_1 g_i`$ belongs to $`X_q`$. Transferring instead to orientation one gives $`c_i+Mm_0 g_i`$. The two scores at the undisplaced column are zero and $-1$ respectively. Evaluating at the favorable endpoints gives

```math
h_{X_q}(w_A)\ge M m_1,\qquad h_{X_q}(w_{A'})\ge -1+M m_0 .
```

This proves (2), since each panel price has target support zero and $`H(y)+q\ge0`$ for every $`y\in X_q`$. This part uses the actual cone, so the conclusion holds for any generating list of that cone. In particular deleting redundant rays, merging duplicates, splitting rays or changing representatives with full knowledge of all the prices leaves it intact. A proper subcone need not permit the exchange.

**Mixtures.** For the complete family of rows, one can allow arbitrary target points for the singleton columns with just the two required levels, and positive row scales. On the column named $i$, zero slack at $`\{i\}`$ forces $`x_i=z`$ almost surely in any word decomposition. Zero slack at $`\{i,j\}`$ then forces $`x_j=0`$ almost surely for every other data label $j$. Thus the pair reading at $`\{i,z\}`$ is $`\epsilon_i=\mathbb E z`$, and every row missing $i$ has slack $`\epsilon_i`$. For at least three data labels, comparing singleton rows with a third column gives a common positive scale $`\epsilon`$ on every proper nonempty row. Keeping the origin, the same exchange yields (2) multiplied by $`\epsilon`$, so the normalized conclusion holds on the proper rows. The scale at the full row need not be determined by singleton columns alone. Unused labels are unrestricted. The sprint's fixed columns do give (2) on all rows.

## Exact boundary of the obstruction

* For a point addition before padding, all $`S_j=0`$ and the columns $`H(p(x))`$ themselves lie in every supplied cone, so zero shift suffices. **On the same padded bodies as above**, the unrefined product factorization retaining the base coefficients on the measured rows also permits zero shift in this case. The positive base cone already contains those columns, with all interval coefficients set to zero. Its width is no larger. One can take the vertex simplex of $`C_n`$ for the starting lift in this unconditional comparison. The starting cost is exponential.
* The adverse test applies after **any** replacement of the starting lifts. Taking $`(Q_0+R_0,2R_0)`$ as the start gives the same conclusion with budget $`a_0+2b_0+4n^2`$. If the new pair includes a full-dimensional common summand, the proof uses its actual finite widths in $B$. The moving cube is separate and all that is required of the other summands is the original support identity.
* In particular, starting with a hypothetical sequence of cost $`o(D^{3/2})`$, the entire fixed-cone failure above can be imposed within $`a_0+b_0+4n^2=o(D^{3/2})`$. Conversely a lower bound of order $`D^{3/2}`$ even just on the widths in (1) with these failures would already bound the initial costs at that order by subtraction. This gives no example meeting the subcubic premise. The missing step is a cost argument that sees the initial factors or a successful choice of **another cone** at an affordable total cost. An argument that infers expensive independent changes from many failed panels must survive (3) with only $n$ prescribed transfers and this one list of generators.

## Sources and verification

The [earlier coupled intervals](https://github.com/amcnamara/research-complexity/blob/8647f8ee2d78c23f94331abf62fb4b2fa0730884/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/limits.md) use measured pairs and prove a worst-row loss for a supplied presentation under simultaneous tightening. The singleton observation above follows their Section 2. [Changing the presentation](https://github.com/amcnamara/research-complexity/blob/c3dfcd59650631db6302cc35f2b9999437589010/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual/result.md) can remove such a loss. [Translated columns](https://github.com/amcnamara/research-complexity/blob/4508d253cdbcad025c179c64da823afbc0fe6a4b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) use the moving cube and segment payments for a restricted set of prices. Here one uses the full matrix, both blocks and all signed common offsets. The mandatory pair rows prevent the kernel from freeing the measured mass. The resulting pairwise support bound handles the lower tail after reoptimization.

For comparison, [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) treat nonnegative rank for nested polyhedra. [Hertrich and Loho, v4, Section 4](https://arxiv.org/pdf/2411.03006v4#page=12) treat virtual formulations. The lower-bound test above is elementary and assumes neither compilation results nor a shifted rank theorem. Searched the program and semantic history for kernels, coupled motion and Minkowski summands, the academic index for virtual extension complexity, and external primary texts. Local coverage included arXiv 316 through 29 December 2026, S2AG CS dated 10 November and Crossref links through July, with selected updates. Reference and citation queries included the two preprints and journal identifiers `10.1287/moor.2014.0694` and `10.1137/25M180130X`. Outgoing references were sparse, journal and preprint coverage is incomplete, and the legacy local index reported staleness. Priority remains open.

[Deficit.lean](Deficit.lean) checks the signed-offset implication from row domination for arbitrary finite lists, the two exchange identities for unrestricted joint coefficients, the scalar support bound and uniform averaging. All four `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. [checks.py](checks.py) checks 810 exact splits including ties, 4,608 exchanges and 165,688 ordered row differences. These are finite arithmetic checks. The geometry, all-size factor identities, normalization, mixtures and cost comparison are hand arguments. No independent verdict is claimed.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-kernel
python3 -B "$d/checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Deficit.lean"
)
node graph/github_math.cjs "$d/deficit.md"
```
