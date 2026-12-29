# Unary descriptions whose endpoint promise enforces agreement

**Candidate construction.** Fix $`s,r\ge1`$. All four words $`x,y\in\{0,1\}^s`$ and $`a,b\in\{0,1\}^r`$ vary independently. Define

```math
 f(x,y)=\bigoplus_{i=1}^s x_i y_i,\qquad
 D(a,b)=\prod_{j=1}^r(1-a_j b_j).
```

We print two unary maps on $`m=1+8s+11r`$ vertex bits. Every data assignment gives a [valid source](../../../../../../CONTROL.md) and the following dichotomy.

* If $`f=D`$, exactly one other endpoint exists, of colour $D$.
* If $`f\ne D`$, both colours occur among the other endpoints.

Thus the free cells are **exactly** the disagreements. Each printed bit is constant or one data literal. Each data bit is recoverable up to complementation at a fixed address. This includes all bits of variable wire names. The construction needs no external test to delete otherwise promised rows.

## A local test for introducing an extra source and sink

Take an acyclic deterministic branching program with $q$ nonterminal nodes, root $o$, and terminal values zero and one. At each node a single raw data bit selects a child. For fixed data write $`e_i`$ for the terminal value reached from node $i$, including nodes outside the path from $o$.

Use one node bit $`z_i`$ and one buffer bit $`h_i`$ per node. Define a map $E$ with output $`E_i(z)`$ equal to zero for a selected zero terminal, $`z_o`$ for a selected one terminal, or $`z_j`$ for a selected nonterminal $j$. This is a constant or a copy after the data have chosen the record. No selector is a vertex input. The root reference is used only in place of the one terminal.

At a fixed point $`z=E(z)`$ we have $`z_i=e_i z_o`$ at **every** node by reverse topological induction. Hence the solutions are zero and, only when $`e_o=1`$, the additional vector $e$. In that case $e$ really is a fixed point by the same node equations. Even a node on an unvisited branch has no independent choice.

For our data take $`q=4s+4r`$ and root $`X_1^0`$. Nodes have a state index $`p\in\{0,1\}`$. Use the conventions $`X_{s+1}^p=A_1^p`$ and $`A_{r+1}^p`$ equal to terminal $`1-p`$.

| Node | Data bit | Child for zero | Child for one |
|---|---|---|---|
| $`X_i^p`$ | $`x_i`$ | $`X_{i+1}^p`$ | $`Y_i^p`$ |
| $`Y_i^p`$ | $`y_i`$ | $`X_{i+1}^p`$ | $`X_{i+1}^{1-p}`$ |
| $`A_j^p`$ | $`a_j`$ | $`A_{j+1}^p`$ | $`B_j^p`$ |
| $`B_j^p`$ | $`b_j`$ | $`A_{j+1}^p`$ | terminal $p$ |

The first part toggles $p$ on each simultaneous one. The second returns $p$ at the first overlap, and $`1-p`$ if there is none. Consequently $`e_o=f\oplus D`$. The program fixes the wiring pattern. Printing evaluates no path.

## The graph and every component

Use the [cyclic disjointness construction](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md) for the first part of the graph. Write vertices as $`(c,t,w,l,z,h)`$, where $c$ is the colour, the next three blocks have length $r$, and the last two length $q$. The cyclic shift satisfies $`(\rho t)_j=t_{j-1}`$ with indices taken modulo $r$. Let $`W_j=w_j`$ when $`b_j=0`$ and $`W_j=l_j`$ otherwise. The displayed products in vector slots are coordinatewise.

```math
\begin{aligned}
 S(c,t,w,l,z,h)&=(t_1,\mathbf1,\rho t,(\neg a)\land \rho t,\mathbf0,E(z)),\\[0pt]
 P(c,t,w,l,z,h)&=(h_o,W,\mathbf0,\mathbf0,h,\mathbf0).
\end{aligned}
```

Each coordinate reads at most one vertex bit. In particular $a$ and $b$ determine printed records. The source $`0^m`$ has predecessor zero. Its nonzero successor $`u=(0,\mathbf1,\mathbf0,\mathbf0,\mathbf0,\mathbf0)`$ has predecessor zero too.

A tail of a mutual edge must equal its predecessor after one successor step. The complete conditions are

```math
 w=l=h=\mathbf0,\quad z=E(z),\quad c=z_o,\quad
 t_j=(1-a_j b_j)t_{j-1}\quad(1\le j\le r).
```

A single zero factor forces every clock bit to zero. Otherwise the constant clock words zero and one are the two possibilities. Together with the fixed-point calculation these equations are also sufficient.

* With $`z=0`$ there is always the source edge to $u$. Exactly for $`D=1`$ there is a second edge from $u$ to $`S(u)`$ of colour one. These are the only edges in this part.
* When $`e_o=1`$, take $`z=e`$. Every allowed clock word gives one extra tail of colour one. Each has no incoming edge because every head has node block zero. Its head has buffer $e$ and therefore has no outgoing edge. The head colour is zero for the zero clock, one for the one clock. These edges are disjoint from the preceding path and from each other. Different tails cannot have the same mutual head since $P$ is a function.

All remaining vertices are isolated. The table counts endpoints other than the distinguished source.

| $f$ | $D$ | Blue sinks | Red sinks | Extra red sources | Answer |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | blue |
| 1 | 1 | 0 | 1 | 0 | red |
| 1 | 0 | 2 | 0 | 1 | free |
| 0 | 1 | 1 | 2 | 2 | free |

## Every printed literal is charged

Use $`\ell=\lceil\log_2(m+1)\rceil`$ bits per name. A constant record has arity zero, zero name, value and a zero padding bit. A copy has arity one, a one-based name and the two table entries zero and one. Thus the $`2m`$ records take $`N=2m(\ell+3)`$ bits at fixed dimension, plus $`O(\log m)`$ if a dimension prefix is desired.

Each variable record selects between two fixed binary strings using one data bit. Therefore even a conjunction inspecting pieces of many names restricts to one data cube or zero. Each $`x_i,y_i`$ has distinct alternative children for its node, including the transition to the first suffix node. Each $`a_j`$ changes a copy to a constant, and each $`b_j`$ changes a predecessor name. A differing cell in each case recovers the parameter up to negation. These facts give both substitutions for literal sums, with no increase in term count or absolute mass in either direction. The $z,h$ coordinates are fully charged parts of the vertex space. No value of a node or buffer is available to a term as an extension variable.

The construction also works for any acyclic branching program testing disagreement with $D$ at cost $`1+3r+2q`$ vertex bits. The reverse substitution requires visible cells for every data variable used by a proposed upper bound.

## Verification

[Agreement.lean](Agreement.lean) checks the fixed-point implication for every decreasing selection of ordinary children, the source, the full set of possible tails on rejection and a red source feeding a blue sink on acceptance. The printed theorems use `propext`, or `propext` and `Quot.sound`. The [pinned cycle proof](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/Cycle.lean) uses at most `propext`, `Quot.sound` and `Classical.choice`. The explicit node table, its interpretation, the mixed counts and the printed-bit substitutions are hand arguments.

[graph_check.py](graph_check.py) serialized and decoded 16,272 assignments for $`1\le s\le3`$, $`1\le r\le6-s`$. It checks literal dependence, the four data classes, both mutuality tests on the endpoints and the predicted extra edges. It checks every one of the $`2^{20}`$ possible tails independently for each of the sixteen smallest assignments. Larger cases use the proved clock and node forms.

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap"
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition
scratch=$(mktemp -d)
git show 135468ef792083e013aca77b1e9478cd22faf3a1:"$base/Cycle.lean" > "$scratch/Cycle.lean"
python3 -B "$ev/graph_check.py"
(
  cd lean
  export PATH="$HOME/.elan/bin:$PATH" LEAN_PATH="$scratch"
  lean -t0 -j 1 -DwarningAsError=true --root="$scratch" -o "$scratch/Cycle.olean" "$scratch/Cycle.lean"
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/Agreement.lean"
)
rm "$scratch/Cycle.lean" "$scratch/Cycle.olean"
rmdir "$scratch"
```
