# Keeping the order while making every open value locally supported

Here is a stress test with **no change of physical order**. It strengthens the earlier examples in two ways. The variable positions themselves pass all the local propagation tests, and the decision along them can be an arbitrary one of the original locally installed affine switch tasks. This gives a sharper boundary for the [rank-window conversion](conversion.md) and for the [lower bound on changes](lower.md).

## Starting object and conclusion

Start on the [base representative network](../l3-observation-height/installation.md#a-subspace-and-its-dual-on-the-routes) at `128979c9f3766ebd265e26e2909f9d77a3f79d3b`. Let $`U_0=C^\perp`$ be its space of free contributions on $M$ edge coordinates, $R$ its number of representatives and $`\iota`$ the unit injection of $n$ designated coordinates independent modulo $`U_0`$. Use $`R,M=\Theta(P)`$, $`M\le 2^{52}R`$. Let $V$ be any linear space of length $n$ supplied by **homogeneous local equations** with terminals at these positions. The equations may have existential variables. Use the [parent label allowance](../l3-dependent-switches/connected.md#realization-with-dependent-directions) at `ffaa5b465627671d3302e976da40e021897242e5`, at most $`2^{13400}`$ local indices and channels per kind per socket. At fixed parameter $`\tau\in\mathbb F_2^M`$ ask

```math
 \exists x\text{ supported on }S:\qquad
 \tau+\iota x\in U_0+\iota V .
 \qquad (1)
```

The input wires are the membership flags of $S$, not the values of $x$. Symbols used inside an equation are choices of an affine witness. This is the dependent template, including arbitrary direction spaces realizable with those local resources. The homogeneous answer space on the permission coordinates is precisely $V$ by independence of the designated units.

For each such fixed layout and parameter one wire substitution at the **same** order sends all masks to a single connected switch family inside $Z$. Each input changes just one port. Opened physical positions are independent exactly when $`V_S=0`$. The new projection has these properties.

* Every coordinate belongs to a nonzero direction of weight at most ten, and no weight-one or weight-two direction or dual direction exists.
* On **every mask**, even on negatives, every listed value at every position survives every round of propagation by all projections onto at most $`cP`$ positions, for a fixed $`c\gt0`$ from the layout. There is no assumption on the probability or order of a prefix.
* Linearly many transversal choices are made independently, with exponentially small uniform probability of the resulting placements. Every partition has [large terminal projections](six.md#exponential-lists-after-propagation-also-on-negatives), including on all negatives. The detector and the fixed ports stay the same along all payload paths.

These properties need no new lower input. This is a forward restriction: a single sufficient observation on all the new families pulls back at no more gates and exactly the same changes on the selected paths. It does not permit choosing separate observations for each layout and declaring them a common observation.

## Linear construction

Use two groups $I,J$ of $R$ free control bits $`b_j`$ each, and write $`w=\sum_I b_j`$, $`u=\sum_J b_j`$. Introduce free scalars $x_i$ as **individual**, unencoded permission positions. Introduce an extra vector

```math
 h_0\in U_0+\iota(V+x)+w\tau .
```

Use a scalar for each of its $M$ positions. Take a set $D$ of information positions of $`U_0+\iota V`$. Include the further scalars

```math
 o_i=x_i+u,\qquad
 p=w+u+\sum_{j\in D}(h_0)_j ,
```

and $R$ separate carriers equal to $u$. The sum defining $p$ is taken on the unshifted vector. All extra contributions so far are homogeneous. Encode **all scalars except $x$** by the six positions $`(c,e,c+e,c+b,e+b,c+e+b)`$ for scalar $b$ with two fresh free bits per block. Translate the last three positions of each $`h_0`$ block by the corresponding bit of $\tau$.

Use the zero closed value everywhere. Close all positions at the controls and the translated blocks. At $`o_i,p`$ close the first three and open the last three. At each carrier use the [three opposite openings](six.md#adversarial-transversals-and-two-fixed-signs), with independent choices of the two orientation bits. Only $x_i$ has its opening controlled by the corresponding input flag. Thus all blocks force their private bits to zero on a full solution, since $`u=w=0`$. They require $`h_0=\tau`$, leaving just (1). On the homogeneous supported system the same argument gives $`h_0=0`$ and exactly the choices $`x\in V_S`$. The other displayed positions are uniquely determined by $x$. This proves the asserted independence equivalence even if existential internal variables are not unique.

In a systematic presentation use $x$, all controls and the information positions of $`h_0`$ as scalar parameters. The latter can be chosen freely after the first two because of the definition of $D$. The form for $p$ connects every control and information bit. Every noninformation $`h_0`$ coordinate varies with at least one such information bit since $`U_0`$ projects onto every individual position. Every $x_i$ connects to the controls via $`o_i`$. The carriers attach to the $J$ group. The local six-position replacement preserves connectedness as in [the lower construction](lower.md#one-factor-even-before-the-lists-are-used). All positions vary and the coordinate functionals are distinct by the private bits and the independent $x_i$. A nonzero direction changing any encoded block has weight at least three. A direction changing only $x$ is impossible by the $`o_i`$ equations. Each encoded position is covered by a local weight-four direction. To cover $x_i$, set $`x=e_i`$, all controls zero, $`h_0=\iota e_i`$, and take all private bits zero. Only one $h_0$ scalar, one $o$ scalar and possibly $p$ change besides $x_i$, proving the bound ten.

## Even the original payload values are supported

Take an arbitrary projection testing at most $`\lfloor R/8\rfloor`$ positions. There is a missing whole control block of each type. Choose $`w=1`$ and either value of $u$ by those untested controls alone. For $`x=0`$ take $`h_0=\tau`$. Use zero private bits except at the carriers where the choices $`c=\alpha u,e=\beta u`$ keep all three selected closed entries zero and vary all the opposite ones. Both values of $u$ together support every listed value except possibly a one at a variable $x_i$. In particular $p$ toggles with $u$, and the translated $h_0$ blocks are zero.

For that remaining value set $`x=e_i`$, choose $`w=1,u=0`$, and take $`h_0=\tau+\iota e_i+a`$ with $`a\in U_0`$. Require $a$ equal to $`\iota e_i`$ on every scalar coordinate whose translated block meets the test. This is possible by the [base surjectivity](../l3-observation-height/installation.md#a-subspace-and-its-dual-on-the-routes) on up to $`R/4`$ positions. The tested translated blocks are zero and the $o,p$ values are permitted. Thus **the original lists themselves** form a fixed point, with no need to shrink some open positions. This is the precise obstruction to using even many overlapping local projections for individual-value propagation. Retaining joint relations is a stronger operation.

For any terminal freeing a whole $I$ block take $`w=1,u=0,x=0,h_0=\tau`$. This meets the exterior lists. Choose the union to release two selected closed positions at many carriers too, giving $`2^{\Omega(R(g/B)^2)}`$ points as in the [earlier argument](six.md#exponential-lists-after-propagation-also-on-negatives) for growing $`g\le B=O(g\ell)`$. Linearly many carrier positions are already opened and all controls are closed at every data rank. This gives exponential rarity by avoiding the controls alone.

## Where the new positions fit

Keep the old base equations as an **inner** homogeneous network generating $h_0$. Use equality channels to send the control parities, add the indicated contributions and compute the sum for $p$ on a spanning traversal. Each $`\tau_j`$ in $`w\tau`$ is a fixed coefficient. In particular this term costs no transmission of a parameter-dependent choice. The inner $`U_0`$ terms are fresh local row combinations. Use distinct labels throughout.

For the **outer** base receiver units, take $`2^{64}`$ disjoint copies of the original local $`C^\perp`$ system on the same representative routes, with separate labels. Each copy has at least $R$ independent receiver units. We require fewer than $`2^{58}R`$ positions in all, and by using at most $`2^{52}`$ units per representative per copy there are fewer than $`2^{117}`$ available receiver units at any one representative. Place the $I,J$ and carrier blocks one each per representative. Generate the private variables and scalars locally at each original receiver, with $p$ assigned to one representative. There are fewer than $`2^{58}`$ output demands per representative. Route the demand bits to arbitrary distinct outer units, naming their coordinates by the final matching. The [integral flow proof](realization.md#placement-and-charge-of-the-substitution) applies with capacity $`2^{117}`$ per representative edge: net demand on a set is at most its own total demand and at most the available units outside. The unit expansion covers both bounds on the smaller side. Use equality channels on those paths, with a separate permutation of the channels at every traversed representative.

The copies require fewer than $`2^{77}`$ base channels per representative edge. Even including the matching, traversals, local registers, a hundred labels per channel visit, and the $`2^{40}+1`$ route bound per socket, all these additional costs fit below $`2^{200}`$ indices of each kind per socket. Together with the old homogeneous equations this fits the parent banks of $`2^{13500}`$. Keep all existing trees in their supplied order. Use one designated permission at each assigned outer unit and insert the routed contributions. Only the translated positions use nonzero outer right sides. Independence modulo the direct sum of the outer base spaces gives the desired affine projection. Extra equations always admit zero when the outer systems are removed. Thus the old local solvability test works in every outer copy simultaneously, with the other signals zero. The [same rigid core translation](../l3-dependent-switches/connected.md#inside-the-actual-disagreement-set) forces the other reviewed bit to zero. As before the affine dichotomy gives the two full required answers on the fixed graph. No new ports were added to it.

One may use several disjoint base pieces with linear total size in (1) **as an inner payload** if their terminals can be routed to the common outer units and the desired projection bound on $U_0$ is available. The latter bound uses a linear-distance base for all payload coordinates, so it does not follow for a direct sum of sublinear pieces. The single-base result above requires neither extra hypothesis.
