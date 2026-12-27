# Reducing the address count on a cubic Tseitin relation

**Claim.** Let $G=(V,E)$ be a connected simple cubic graph, $`n=|E|`$, with Boolean vertex charges of odd total parity. Let $`M\ge4`$ and $`2\le m\le M`$. A separate map for each player and a fixed decoder for each output can reduce the full $M$-address Tseitin search on $G$ to the full $m$-address clause search of an unsatisfiable CNF with

```math
N=\Theta(nM/m)\ \text{variables},\qquad
P=\Theta\left(n(M/m)^3\right)\ \text{clauses},\qquad
\text{arity at most }9.
```

Both orders are necessary even if the decoder is only required to produce a defective source **vertex**, and the clause lower bound allows any fixed arity. There is no degree or expansion assumption beyond the stated hypotheses for this reduction. Expansion matters for the [lower bounds on DAG size](application.md).

A correct target answer on the mapped pair must always decode to a correct source answer. No transcript, extra queries or pair-dependent decoding are allowed. The target formula may be chosen for the source instance. In particular these cost bounds do not apply to all possible arguments for small gadgets. They measure the cost of replacing the relation as well as the address alphabet.

## Construction

Take an even $`B\ge4`$ with $`B\ge\lceil M/(m-1)\rceil`$, minimal subject to these constraints. Pad the last groups of the source tables with zeros to length $`B(m-1)`$. Take a simple cubic graph $H$ on the $B$ slots. Use the following variables.

* On each $`e\in E`$ use $B$ data bits $`y_{e,j}`$, $B$ selector bits $`s_{e,j}`$ and $B+1$ prefix bits $`p_{e,0},\ldots,p_{e,B}`$.
* At each $`v\in V`$ take a copy of the edges of $H$, with one vertical bit per edge. These connect the slots at $v$.

Use two unit clauses per edge to set $`p_{e,0}=0`$ and $`p_{e,B}=1`$. For each $j$ forbid all but the three patterns

```math
(p_{e,j-1},p_{e,j},s_{e,j})\in
\{(0,0,0),(0,1,1),(1,1,0)\}.
```

Thus each edge selects exactly one slot $`a_e`$. Use the same transposition $`\pi_e=(1\ a_e)`$ at both endpoints, the identity when $`a_e=1`$. At vertex $(v,j)$ require the parity of the three bits $`y_{e,\pi_e(j)}`$ on incident edges together with the three incident vertical bits to equal the charge of $v$ for $j=1$ and zero otherwise. Every bit used by these parity checks appears twice across all checks, since each $`\pi_e`$ is a permutation. Their right sides sum to one modulo two. Thus the formula is unsatisfiable even on inputs unrelated to the reduction.

Implement each check by forbidding each wrong assignment to its six bits under each applicable guard, one clause per forbidden assignment. At slot one the $`B^3`$ guards specify the three selected indices by requiring the corresponding selector bits to be one. At a slot $`j\ne1`$ use just the eight guards specifying the three values $`s_{e,j}`$. An incident input there comes from position one if that bit is set, from position $j$ otherwise. Every guard uses three literals. This avoids a further factor of $B$. There are $`|V|=2n/3`$ vertices and $`3B/2`$ vertical edges per vertex. The exact counts are

```math
N=n(4B+1),\qquad
P=n(2+5B)+32|V|\bigl(B^3+8(B-1)\bigr).
```

## Input and output maps

Write a source address as $`(a_e,t_e)`$ with $`1\le t_e\le m-1`$. Use target locations $`0,\ldots,m-1`$.

1. Alice knows $`a_e`$ and can set every selector and prefix bit by choosing location zero or one in a public table that returns the chosen bit. Bob supplies those same public tables on every input.
2. For $`y_{e,j}`$ Bob supplies a zero followed by group $j$ of his source table. Alice chooses $`t_e`$ for $`j=a_e`$, and zero otherwise. All vertical bits are forced to zero by Bob.
3. Thus only position $`a_e`$ can be nonzero on each edge. The swap sends its value, exactly the source selected bit, to slot one at **both** endpoints. Every other slot has charge zero and all incident values zero. The prefix and selector rules hold.

Consequently only slot-one parity clauses can fail. The clause name encodes the source vertex and all three horizontal falsifying bits by its forbidden assignment. Drop the guards and the three vertical bits. This gives a fixed original falsified Tseitin clause, or just its vertex. Unattained labels can have any fixed output. Omitting the reserved zero is unsafe. With all source cells one and charge one at $v$, filling inactive positions with data ones would yield a defect at a nonfirst slot at $v$ while the original vertex is correct.

The maps pull any target rectangle or triangle DAG back to a source DAG with no added nodes, by taking preimages at every node exactly once, as in the [face proof](width.md). The target inputs are still the full product. Only the lower-bound proof uses the image of these maps. The source inputs cost $`n\lceil\log_2 M\rceil`$ and $nM$ bits. The target costs $`N\lceil\log_2 m\rceil`$ and $Nm$ bits. At $m=2$ these are $N$ and $2N$ with $`N=\Theta(nM)`$, whereas $`P=\Theta(nM^3)`$. A list of clauses using binary variable indices has an $`O(P\log N)`$ bit description. That list describes the fixed relation and is not a player input.

## Why both input maps cost information

Use any local maps as above to a total relation. On a connected odd instance there is an assignment with a unique defect at any prescribed vertex. Start from the zero assignment and pair up the even set of locations where its defect vector differs from the desired one. Flip the edges of a path between each pair, adding the changes modulo two. Flipping one further edge incident to the unique defect moves it to the opposite endpoint. These two words have disjoint sets of legal vertices.

If two Alice strings differ at an edge, Bob can keep every other table constant and use just the two differing positions to produce such a pair of words. Equal Alice images would give a common target input and hence a common legal source vertex. Therefore the row map is injective. For Bob, reserve the first two entries in **every** source table as zero and one. If two such columns differ at any remaining position on an edge, Alice can select this position and use the reserved entries on other edges to arrange the same pair of disjoint outputs. Thus the column map is injective on these $`2^{n(M-2)}`$ columns. In particular

```math
N\log_2 m\ge n\log_2 M,\qquad mN\ge n(M-2).
```

This proof uses no arity constraint. Grouping and swapping are within a constant factor of the necessary variable count for $`2\le m\le M`$.

## Why the number of clauses is cubic in the ratio

Suppose every target clause uses at most $k$ variables, with $`k\ge1`$. Fix a source vertex $v$ and a word defective only at $v$. Outside its star fix Alice's addresses and give Bob constant tables from this word. Vary the three star addresses over $`[M]^3`$ and fill the three Bob tables with independent unbiased bits. In expectation $`M^3/8`$ triples reproduce the specified word. At each such triple **some** target clause decoded to $v$ must be false.

For one such target clause let $T$ be the random set of triples at which it is false. All target addresses have already been determined as functions of the source row. Only the at most $km$ Bob bits of that clause's target tables can change $T$, even for nonlinear input maps. Thus $T$ has at most $`2^{km}`$ possible values.

For a fixed possible set $F$ let $`\ell(F)=\max_i|\pi_i F|`$ be its largest one-coordinate projection size. On the event $T=F$, every triple of $F$ must give **wrong parity** at $v$. Fix the other two source tables, choosing the remaining axis to attain $`\ell(F)`$. For each projected position pick one triple using it. Its parity constraint fixes that position's bit uniquely. Conflicting requirements only reduce the probability. Hence

```math
\Pr[T=F]\le2^{-\ell(F)},\qquad
\Pr[\ell(T)\ge km+j]\le2^{-j}\quad(j\ge0).
```

No independence after conditioning on target tables was used. The first probability was bounded by the unconditional probability of the source parity conditions. For the following summation, group by the actual $b=km$ bits. For any one code yielding $F$, its probability is also at most $`2^{-\ell(F)}`$. Sets with $`\ell(F)\le b`$ contribute at most $`b^3`$ in total to $`\mathbb{E}|T|`$, since $`|F|\le\ell(F)^3`$. For $`\ell(F)=b+j`$ with $`j\gt0`$, the contribution per code is at most

```math
(b+j)^3 2^{-(b+j)} \le b^3(j+1)^3 2^{-(b+j)} \le 8b^3 2^{-b}.
```

The last inequality follows by checking $`0\le j\le3`$ and observing $`(j+2)^3\le2(j+1)^3`$ thereafter. Summing over at most $`2^b`$ codes bounds the expected contribution of one clause by $`9b^3`$. Sum over the clauses decoded to $v$, then over the disjoint label classes to obtain

```math
P\ge \frac{|V|M^3}{72(km)^3}.
```

This matches the construction at bounded arity, including when $m$ grows. At fixed $m$ it also rules out clause counts linear in $N$ at optimal variable cost when $M$ grows. The same projection argument gives a power $d$ for any fixed regular degree $d$, using $`2^{-d}`$ as the probability of matching and the boundedness of $`(j+1)^d 2^{-j}`$.

**Comparison.** The [launch report](../../reports/2026-12-27-032445-startup.md) at `5818c8aaf823d0ac52c7f7093bc221a891c0adf4` and [TRACE's private-word argument](../lift-trace/Forced.lean) at `22b787595368522983ae5bd815214d7a8cbcd9ad` explain the fixed-range cost by crossing triples with opposite unselected cells. Indeed a clause at two addresses splits into at most $`2^k`$ rectangles by its local address pattern. A rectangle with a fixed source clause cannot contain two private pairs differing on the local triple, since a cross would change a prescribed literal. The projection proof above needs only vertex labels, works without connected vertex deletions and pays $`m^3`$ instead of $`m^k`$ in the comparison at arity $k$. A graph construction pays for tuple vertices explicitly. Here the tuples are clauses on shared variables, which accounts for the different variable budget. These arguments do not restrict arbitrary redesigned DAGs to one simulation.

**Prior projection argument.** The [24 December OpenGoat discussion by ChihweiLHBird, entry beginning acb5955f](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) already uses the largest projection and independent prescriptions for an indexed four-symbol source, as flagged by the supervisor. There the violation is disagreement across an edge, giving two projected axes, and each bounded-degree target vertex at fixed gadget size yields constantly many labelled rectangles. Here a source parity violation uses three axes. For growing $m$ we group all local address patterns of a target clause by the $km$ table bits, so the loss in the lower bound is cubic in $m$ even for higher fixed arity. This calculation assumes a fixed source vertex per target clause. It makes no priority claim.

## Check coverage

In this ticket directory run `python3 -B check.py`. For $`G=H=K_4`$ it gives 102 variables and 11,396 clauses. It checks all local prefix strings and slot guards, keeping unselected table entries symbolic before enumerating selected bits and both charges. The 4,096 and 32,768 local cases use two and three target addresses respectively. The separate 512 projection checks range over all subsets of binary triples and both charges. These are local checks, not a count of complete protocols.

Run the [Lean replay](width.md) with `Switch.lean` in place of `Face.lean`. Lean 4.19.0 checked `LocalIndex.rows`, `columns`, `determined` and `switched`. The first two assume the stated disjointness property for each coordinate and an arbitrary total target with fixed decoding. The third checks uniqueness along a projected axis. The last checks one transposed data bit including inactive slots. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

[Cost.lean](Cost.lean) checks the entire finite estimate for one label, including the parity projection, the counting over arbitrary code fibers and the factor nine. `TripleCost.per_label` counts pairs of a full three-table input and a triggered triple. It assumes a code with at most $`2^b`$ values where $`b\ge1`$, a set of triples per code and wrong parity for all triggered triples. Its axiom report is `propext`, `Classical.choice` and `Quot.sound`. The interpretation as a clause, summation over vertex labels, graph arguments, CNF construction and full DAG bounds are by hand. For this file use the pinned Mathlib checkout from the repository root.

```sh
set -e
d="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -j 2 -DwarningAsError=true --root="$d" "$d/Cost.lean"
```
