# Which recombinations survive?

**Decision for SUM.** All four recombinations remain maximizing **terms** through a fixed winning context at one price. Both crosses can fail to be vertices already at the sum. Even if all four are vertices there, both crosses can lose extremality downstream. This happens on a nonzero common price in the prescribed model, with two different original words, two forbidden cross residues and no alternative production of either surviving diagonal. So a bound that requires every such square to remain visible fails. The unrestricted size question is open.

Use the [sprint model](../../../../SPRINT.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. At fixed length the one DAG uses zero, coordinate prices, binary maximum and ordinary addition. All physical gates count once. Validity requires equality to correlation support modulo two for every signed integer price, with no promise on ties or on the cost of a lattice summand. Everything here is a structural test of that lower-bound argument.

## Three observations at a price

Write $`T_g`$ for the finite set of formal slopes at wire $g$. A maximum takes a union and addition takes all pairwise sums. The wire polytope is $`P_g=\mathrm{conv}(T_g)`$. A term may be

1. tied for the optimum at the common price $w$,
2. a vertex of that face, hence the unique optimal slope at some arbitrarily small generic perturbations of $w$, or
3. the slope selected under **one specified** perturbation, used on all wires.

The third property implies the second when the perturbation refines the face and isolates each winning slope. The second implies the first. For the perturbation statement, separate the vertex strictly from the other finitely many face terms, then perturb within an open set. Terms outside the face have positive gaps. Distinct derivations of an identical slope need never separate.

Only output vertices are forced to have word residues. Indeed on an open common cone for a vertex and a word take a rational price, then a sufficiently large integer multiple so it and each unit-coordinate shift remain inside. Subtract value congruences to recover each slope coordinate modulo two. Any output vertex has such a cone. At $w$ any incident word obtained this way maximizes the target at $w$ by continuity. See also the [sprint argument, section 2](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically). This uses no compilation or summand theorem.

**First test, before discarding terms.** The specified padding $`\sum_i\max(0,w_i,2w_i)`$ has formal slopes $`\{0,1,2\}^D`$, all tied at zero. Its hull is $`[0,2]^D`$. Each slope with a one is a midpoint by changing that coordinate to zero and two. The corners have zero residue and independent sign choices expose all of them. Thus an additive cost linear in $D$ permits every formal residue over any fixed original term with no change in parity. The following examples do not assume any pruning.

## What a fixed consumer guarantees

Expand the output at $w$ by following one winning input per maximum and both slots at sums. In the unfolded expression mark **one occurrence** of a reached wire $g$. The other chosen leaves add to a fixed slope $c$. The set $`c+T_g`$ lies in the formal output, even with additional occurrences of $g$ or its ancestors in other branches. All maximizing members of $`T_g`$ give maximizing output terms in this context. This follows by substitution all the way to the root. Each sum adds a fixed sibling optimum and each selected maximum retains its value. Unfolding certifies membership only and does not charge a copy as a new gate.

At $`g=u+v`$, if $`a_0+b_0`$ and $`a_1+b_1`$ maximize with $`a_i\in T_u,b_i\in T_v`$, both components of both sums separately maximize. Thus **every** $`c+a_i+b_j`$ maximizes. The same is true inside each other winning context at this price. One can also replace multiple disjoint occurrences independently in the expansion. A physical winner choice at a reused maximum need not realize those choices jointly. If all $k$ occurrences of $g$ are replaced coherently while the rest is fixed, the change is multiplied by $k$, and an even multiplicity erases it modulo two.

A nonvertex cannot regain extremality by translation in a fixed context. A strict convex combination remains one after translation. A vertex can lose extremality. At a sum a particular pair of slopes is a vertex exactly when one price strictly exposes both among the respective distinct terms. This follows by independently varying one component and then adding the two strict comparisons. At a subsequent maximum one must still beat every distinct alternative slope. These tests apply to all occurrences and bypasses at once.

## Two failures at the same proper face

Use coordinates in the order first bit, second bit, pair. Write $`e,f,v`$ for the three unit vectors and set

```math
 B=\{0,e,f,e+f+v\},\qquad
 u=e+v,\quad z=e+2v,\quad
 R=C_2+[0,2v],\qquad w=(0,-1,0).
```

The face of $R$ at $w$ is the rectangle with corners $`0,e,2v,z`$. Exactly the words with second bit zero maximize the target. The slopes $`v,u`$ are midpoints of opposite sides. Neither residue belongs to $B$.

**Failure at a sum.** Split the segment into two uses of $`A=[0,v]`$. At $`A+(C_2+A)`$ the choices $`(0,0)`$ and $`(v,u)`$ give the vertices $`0,z`$. The crosses give $`u,v`$. Reusing one physical $A$ would require inconsistent choices for these crosses in a single strict evaluation. Both are genuine terms tied at $w$. This example also works with two separate copies of that comparison.

**Failure after a sum.** Set $`S=[0,u]+[0,v]`$. Its four vertices $`0,u,v,z`$ all tie at $w$. Use the same physical sum three times in $`T=(S+S)+S`$ and take the final hull with the six individual points

```math
 H=\{3r:r\in B+\{0,2v\},\ r\notin\{0,z\}\}.
```

All coefficients are nonnegative integers, so these fixed points use only the allowed inputs and additions. All hulls can use binary maxima. Since $`S\subseteq R`$ and $T$ supplies the two omitted points, the output is exactly $`3R=C_2+2(C_2+[0,3v])`$. This checks all signed prices and ties. Neither diagonal is in the bypass. The following prices strictly expose the indicated slopes. Scaling the second coordinate further negative and normalizing gives refinements arbitrarily close to $w$.

| Price | At $S$ | At $T$ | Output |
|---|---|---|---|
| $`(-1,-10,-1)`$ | $0$ | $0$ | $0$ |
| $`(1,-10,1)`$ | $z$ | $`3z`$ | $`3z`$ |
| $`(-2,-10,1)`$ | $v$ | $`3v`$ | $`6v`$ |
| $`(2,-10,-1)`$ | $u$ | $`3u`$ | $`3e`$ |

The entire expansion through $T$ has terms $`iu+jv=(i,0,i+j)`$ for $`0\le i,j\le3`$. Except when both counts are zero or both three, the last coordinate lies strictly between zero and six. Moving it up and down by one gives distinct points of the output rectangle with the original term as midpoint. Thus no mixed occurrence pattern rescues either cross. In particular, even the *coherent* triples for the two crosses fail. At the common price all of these remain tied through the very same branch. There is no deletion of formal terms.

## What remains true in smaller faces

* On a generic target edge wall with primitive direction $`d=p(y)-p(x)`$, avoid every equality of distinct wire terms whose hyperplane does not contain the wall. Every within-wire change is then parallel to $d$ and is an integer multiple because a coordinate of $d$ is a unit. If two output terms in a fixed context differ in residue, exactly one of the two summand changes is odd. The crosses repeat the two residues, even when they lie strictly inside the edge. For example $`[0,e]+[0,2e]`$ has inner terms $`e,2e`$ between the extremes. The two forbidden residues above use a nongeneric tie on the target wall.
* Suppose each summand face is a segment, their directions are independent, and a **convex open set** of perturbations keeps the same outside translation and consumers valid. If it strictly exposes the two opposite diagonals at two perturbations, it also strictly exposes at least one cross. Map perturbations linearly to the two endpoint score differences. The image is open and convex in the plane by independence. A segment between opposite quadrants either passes through a mixed quadrant or through the origin, where openness gives both mixed quadrants. One then avoids all other accidental ties. The final competing branch in the example violates this convex-set hypothesis.
* In all dimensions, if two distinct diagonal word residues have both components changing modulo two, at least one cross has a forbidden residue. Otherwise the two unordered pairs have the same nonzero sum in characteristic two. A changed single bit identifies an index where one word has a one, and its pair products recover the remaining bits of that word. The singles recover the other. The crosses cannot equal either diagonal since both components changed. Repeated **diagonal** residues do not support this argument.

## Other controls and verification

The final comparison in $`\max(w_1,\sum_{i=2}^D\max(0,w_i))`$ realizes all $`2^{D-1}`$ differences with first bit one. Choose signs freely and take $`w_1`$ equal to the positive sum. These ties occur at varying prices. No count of directions alone prices this gate repeatedly.

In a four-by-four bipartite matching, allow two disjoint two-by-two diagonal blocks and swap independently in each. All four resulting perfect matchings are vertices, tied together by penalizing off-block edges. Giving weight one to the edges of any one matching strictly selects it. The two diagonal sums agree over the integers. Thus even the distinct-pair premise used for correlation fails in this control. No matching compiler assumption is needed.

Replay from the checkout root.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum
python3 -B "$d/controls.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cross.lean")
```

[Exact replay](controls.py) checks the six-coordinate padding, both two-bit examples including all 64 triples and their 16 slopes, the 256 changes in dimension nine and the four matching labels. [Lean 4.19.0](Cross.lean) checks the signed integer identity and parity, four comparisons with the bypass and the common tie, the count inequalities and midpoint arithmetic for any number of uses, and the implication from a maximizing midpoint to tied endpoints. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. Formal term expansion, exposure, the general geometric statements and the bounds discussed in other records are separate from this Lean check.

**Attribution.** The [brief](../../../../SPRINT.md#what-could-break-the-lower-bound) supplies the padding and varying-direction controls. [Jukna, ECCC TR16-123, Theorem A and Lemma 10](https://eccc.weizmann.ac.il/report/2016/123/download/) and [the inside-set note, Claim 1](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) test the ambient generated set in both crossed positions. The examples refute replacing that condition by distinct pair sums among visible residues alone. They do not challenge the cited results. The evidence here is an author argument, with independent review and priority open.
