# One restriction of the designated matching seed

Fix the [three-slot graph](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) on $h$ vertices per shore. Use its actual numbering, torus side $`R=\lfloor\sqrt{h/C}\rfloor`$, original number $C$ of kinds after splitting, and its padding. Take $h$ large enough for $`R\ge1`$. A bit is present for each of three positions per left vertex. Several flags per row can be one, and invalid slots and optional trailing bits have no effect. Write $`F_h`$ for perfect matching on this cube.

Let $`P_r`$ denote perfect matching on the [smaller design](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/host.md#sizes) on $`r^2`$ points, with one independent bit per allowed design edge. Its parameters are exactly (10) there, using two colors per directed move. Use the [design graph](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Inputs.lean#L129-L154) before the port construction. Its vertices on each shore at each point are partitioned by two nodes, pigeon and hole. Edges are allowed within a node and between neighboring nodes in either direction across the shores. Each cross-point edge goes along one of the eight moves since their inverses are included. Represent each allowed pair only once. At all ones, matching twins within nodes suffices. The input length of $`P_r`$ is $`O(r^2)`$ since all local counts and degrees are absolute constants.

**Projection.** With $`t,\ell,r`$ from [the placement lemma](routing.md) and $`R\ge\ell`$, there is a single simultaneous restriction such that

```math
F_h\big|_{\rm pins}=\bigwedge_{j=1}^{t} P_r(x_j),\qquad
b:=r^2=\Theta\left(\frac{h}{t\,\log_2^{17/16}(t+2)}\right).
\qquad (6)
```

All $`x_j`$ use disjoint sets of slots. Every variable occurs at just one slot. The size follows from $`CR^2\le h\lt C(R+1)^2`$ and $`\lfloor R/\ell\rfloor\ge R/(2\ell)`$. The smaller components use the design on which the positive separation is tested. They need no new copies of the large host's padding, colors or paths.

## Capacity in the fixed graph

Before splitting, each physical point has $`B_*=2(L_*D_*J_{P*}+1)`$ indices per shore. By the [blueprint](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L52-L92) any pair of indices can be joined from left to right when their points coincide or differ by an allowed step. Indeed some shuffle sends the given first index to the second. The degree of the final three-slot host is restored below.

Each logical point of $`P_r`$ needs at most $`B=2LDJ_P`$ indices per shore, for $`D=16`$. We check the extra room for **all** the paths, since mere inclusion of one design would not suffice. From [the comparison of constants](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/host.md#sizes), $`D_*=2^{51}`$, $`J_P\le J_{P*}`$ and $`K_-=(4(DJ_P)^2)^{J_P}\le K_{-*}`$, with [the same density formula](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Conditions.lean#L146-L147) at starred parameters. In particular $`\log_2 J_P\le \log_2 K_-`$. Put $`U=\log_2(8D_*K_{-*})`$. Then

```math
\begin{aligned}
\log_2 T(K_-) &\le 5000\cdot 10^7\cdot130U,\\[0pt]
\log_2 L &\le 16 + 2\cdot5000\cdot10^7\cdot130U,\qquad
\log_2 B\le 10^{14}U,\\[0pt]
\log_2 B_* &\ge 2\cdot601\cdot40D_*U\gt 10+\!2\log_2 B.
\end{aligned}
\qquad (7)
```

The first line uses $`128+\lceil\log_2 K_-\rceil\le130U`$. The last follows from the [original block count](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L41-L52) and [tolerance](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/Approximation.lean#L177-L185). Thus even $`544 B^2`$ indices fit. No parameter of the host has been enlarged.

## Wiring along a path

Choose the placement independently of the inputs. At each physical point reserve separate indices for the following uses, with the same reservation on both shores.

1. Each singleton request receives its logical vertices, using the same injection on the two shores. Edges within a logical point use direct old pairs. This includes moves that are loops on small tori.
2. For each directed edge between distinct logical points, choose one directed move request giving that ordered pair. One request carries at most $`B^2`$ different logical edges. For each such edge give it one private index at each **internal** point of its simple path. Distinct paths can meet, including at someone else's endpoint. They use disjoint indices by (7).
3. Pair every unreserved old index to itself with a fixed edge of value one.

For one logical edge with left endpoint $u$, right endpoint $v$ and successive private indices $`w_1,\ldots,w_k`$, use the consecutive pairs in the list $`u,w_1,\ldots,w_k,v`$, always going from the left of the previous index to the right of the next. The first pair reads the edge bit. All later pairs are pinned to one, as is the twin edge at each $`w_i`$. For $`k=0`$ only the bit is used. Set every unlisted pair to zero. The allocated pairs are distinct since interiors are private and direct logical pairs are unique. A pair specified at a point is available by the stay move.

In a matching the right copy of $`w_i`$ takes either the incoming pair or its twin. The left copy takes either the outgoing pair or the same twin. Thus incoming and outgoing choices coincide. Induction forces the whole path on or off, and a used path requires its bit. Conversely use every consecutive pair on selected paths and all the twins on unselected paths. This gives the equivalence with independent logical matchings, even on rows with several present candidates.

## Returning to the exact slots

For each retained old pair choose a single color that realizes it. Set just that external edge to the assigned bit or constant. Set every other external edge, including duplicate colors, to zero. A port edge joins the two ports of its own color, so these choices agree at both ends. In the [original split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60) keep all the internal path edges at one. The $`c-1`$ links of a path with $c$ ports must use distinct ports, leaving exactly one port for an external edge. Deleting any chosen port leaves two even paths with internal matchings. This extends every old matching, and every split matching contracts to an old one.

Pin the isolated padding pairs to one and the unused positions to zero. Each edge is written at its prescribed slot on the left. This proves (6) by pinning a **single** old input cube. All choices are independent of the circuit and its coins.
